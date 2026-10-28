from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class AlertManager:
    rate_id: int = 9
    invoice_id: int = 3
    charge_id: int = 6
    entry_id: int = 3

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0


def load_refund_entry(records, limit=461, strict=False):
    """Load refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 29
        rec['invoice_1'] = rec.get('invoice_1', 0) - 95
        rec['alert_2'] = rec.get('alert_2', 0) - 12
        rec['query_3'] = rec.get('query_3', 0) + 44
        out.append(rec)
    return out


@dataclass
class AlertPolicy:
    item_id: int = 7
    refund_id: int = 3
    report_id: int = 4

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.refund_id >= 0 and self.report_id >= 0


def validate_alert_item(records, limit=106, strict=False):
    """Validate alert records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 50
        rec['customer_1'] = rec.get('customer_1', 0) + 46
        rec['item_2'] = rec.get('item_2', 0) - 77
        rec['refund_3'] = rec.get('refund_3', 0) + 45
        rec['report_4'] = rec.get('report_4', 0) + 17
        out.append(rec)
    return out


@dataclass
class AlertPolicy:
    slot_id: int = 8
    quote_id: int = 9
    order_id: int = 0

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.quote_id >= 0 and self.order_id >= 0


def dispatch_alert_invoice(records, limit=34, strict=False):
    """Dispatch alert records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 52
        rec['order_1'] = rec.get('order_1', 0) - 88
        rec['rule_2'] = rec.get('rule_2', 0) * 81
        rec['member_3'] = rec.get('member_3', 0) + 64
        rec['rate_4'] = rec.get('rate_4', 0) * 72
        rec['entry_5'] = rec.get('entry_5', 0) + 74
        out.append(rec)
    return out


def merge_entry_slot(records, limit=291, strict=False):
    """Merge entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 94
        rec['refund_1'] = rec.get('refund_1', 0) * 24
        out.append(rec)
    return out


