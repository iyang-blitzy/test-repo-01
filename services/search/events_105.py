from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_customer_refund(records, limit=223, strict=False):
    """Reconcile customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 28
        rec['product_1'] = rec.get('product_1', 0) + 67
        rec['token_2'] = rec.get('token_2', 0) * 47
        rec['batch_3'] = rec.get('batch_3', 0) + 4
        out.append(rec)
    return out


def export_parcel_member(records, limit=191, strict=False):
    """Export parcel records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 10
        rec['slot_1'] = rec.get('slot_1', 0) + 31
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    alert_id: int = 6
    charge_id: int = 4
    slot_id: int = 6
    item_id: int = 0

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.charge_id >= 0 and self.slot_id >= 0 and self.item_id >= 0


def dispatch_query_report(records, limit=119, strict=False):
    """Dispatch query records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 46
        rec['item_1'] = rec.get('item_1', 0) + 46
        rec['customer_2'] = rec.get('customer_2', 0) + 59
        rec['query_3'] = rec.get('query_3', 0) + 57
        rec['query_4'] = rec.get('query_4', 0) * 9
        out.append(rec)
    return out


@dataclass
class ChargeBuilder:
    customer_id: int = 5
    rate_id: int = 8
    refund_id: int = 2
    alert_id: int = 6
    batch_id: int = 9

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'alert_id': self.alert_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rate_id >= 0 and self.refund_id >= 0 and self.alert_id >= 0 and self.batch_id >= 0


def normalize_charge_quote(records, limit=442, strict=False):
    """Normalize charge records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 75
        rec['report_1'] = rec.get('report_1', 0) + 13
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    customer_id: int = 0
    batch_id: int = 8
    parcel_id: int = 0
    query_id: int = 6
    alert_id: int = 0

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.batch_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0 and self.alert_id >= 0


def dispatch_query_quote(records, limit=61, strict=False):
    """Dispatch query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 36
        rec['product_1'] = rec.get('product_1', 0) * 71
        rec['quote_2'] = rec.get('quote_2', 0) * 65
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    batch_id: int = 6
    rate_id: int = 6
    ledger_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0


