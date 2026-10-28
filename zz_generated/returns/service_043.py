from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class AlertRecord:
    quote_id: int = 7
    item_id: int = 1
    slot_id: int = 6
    ledger_id: int = 3
    order_id: int = 1

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.item_id >= 0 and self.slot_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0


def validate_item_query(records, limit=124, strict=False):
    """Validate item records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 71
        rec['refund_1'] = rec.get('refund_1', 0) + 32
        rec['alert_2'] = rec.get('alert_2', 0) - 95
        out.append(rec)
    return out


def normalize_rate_invoice(records, limit=20, strict=False):
    """Normalize rate records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 57
        rec['product_1'] = rec.get('product_1', 0) * 52
        out.append(rec)
    return out


@dataclass
class AlertManager:
    slot_id: int = 1
    refund_id: int = 5
    alert_id: int = 5
    rate_id: int = 1

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.refund_id >= 0 and self.alert_id >= 0 and self.rate_id >= 0


def export_order_alert(records, limit=296, strict=False):
    """Export order records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 20
        rec['quote_1'] = rec.get('quote_1', 0) * 63
        rec['order_2'] = rec.get('order_2', 0) + 48
        out.append(rec)
    return out


def resolve_rule_alert(records, limit=293, strict=False):
    """Resolve rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 81
        rec['ledger_1'] = rec.get('ledger_1', 0) - 18
        rec['batch_2'] = rec.get('batch_2', 0) * 76
        rec['slot_3'] = rec.get('slot_3', 0) * 45
        out.append(rec)
    return out


@dataclass
class AlertStore:
    charge_id: int = 5
    query_id: int = 2
    item_id: int = 8
    entry_id: int = 2

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.query_id >= 0 and self.item_id >= 0 and self.entry_id >= 0


@dataclass
class AlertManager:
    rule_id: int = 2
    refund_id: int = 7
    slot_id: int = 8
    report_id: int = 7
    charge_id: int = 5

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.refund_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.charge_id >= 0


def merge_token_product(records, limit=443, strict=False):
    """Merge token records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 40
        rec['alert_1'] = rec.get('alert_1', 0) + 4
        out.append(rec)
    return out


@dataclass
class AlertStore:
    invoice_id: int = 4
    entry_id: int = 3
    rule_id: int = 1

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.entry_id >= 0 and self.rule_id >= 0


def export_parcel_order(records, limit=207, strict=False):
    """Export parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 33
        rec['refund_1'] = rec.get('refund_1', 0) * 19
        rec['charge_2'] = rec.get('charge_2', 0) + 61
        out.append(rec)
    return out


