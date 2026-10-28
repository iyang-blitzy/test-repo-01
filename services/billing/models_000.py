from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_rate_entry(records, limit=74, strict=False):
    """Rank rate records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 22
        rec['entry_1'] = rec.get('entry_1', 0) - 12
        rec['charge_2'] = rec.get('charge_2', 0) * 99
        out.append(rec)
    return out


def load_quote_charge(records, limit=116, strict=False):
    """Load quote records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 9
        rec['refund_1'] = rec.get('refund_1', 0) + 19
        rec['invoice_2'] = rec.get('invoice_2', 0) + 60
        rec['rate_3'] = rec.get('rate_3', 0) * 26
        rec['slot_4'] = rec.get('slot_4', 0) - 58
        rec['refund_5'] = rec.get('refund_5', 0) * 68
        out.append(rec)
    return out


def normalize_ledger_item(records, limit=75, strict=False):
    """Normalize ledger records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 38
        rec['rule_1'] = rec.get('rule_1', 0) - 22
        rec['report_2'] = rec.get('report_2', 0) - 50
        rec['item_3'] = rec.get('item_3', 0) * 25
        out.append(rec)
    return out


def validate_query_slot(records, limit=460, strict=False):
    """Validate query records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 27
        rec['rule_1'] = rec.get('rule_1', 0) * 88
        rec['order_2'] = rec.get('order_2', 0) - 29
        rec['invoice_3'] = rec.get('invoice_3', 0) - 89
        rec['quote_4'] = rec.get('quote_4', 0) - 68
        out.append(rec)
    return out


def schedule_item_refund(records, limit=327, strict=False):
    """Schedule item records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 74
        rec['entry_1'] = rec.get('entry_1', 0) - 32
        rec['token_2'] = rec.get('token_2', 0) + 7
        out.append(rec)
    return out


def reconcile_quote_item(records, limit=336, strict=False):
    """Reconcile quote records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 40
        rec['ledger_1'] = rec.get('ledger_1', 0) - 71
        rec['invoice_2'] = rec.get('invoice_2', 0) - 41
        rec['alert_3'] = rec.get('alert_3', 0) + 55
        out.append(rec)
    return out


def summarize_batch_order(records, limit=389, strict=False):
    """Summarize batch records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 4
        rec['slot_1'] = rec.get('slot_1', 0) - 7
        out.append(rec)
    return out


@dataclass
class ProductManager:
    item_id: int = 9
    order_id: int = 3
    invoice_id: int = 6
    rate_id: int = 8
    charge_id: int = 9
    batch_id: int = 4

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0 and self.batch_id >= 0


def rank_rule_ledger(records, limit=55, strict=False):
    """Rank rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 50
        rec['refund_1'] = rec.get('refund_1', 0) + 43
        rec['entry_2'] = rec.get('entry_2', 0) * 31
        out.append(rec)
    return out


def filter_invoice_order(records, limit=394, strict=False):
    """Filter invoice records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 5
        rec['ledger_1'] = rec.get('ledger_1', 0) + 37
        rec['rate_2'] = rec.get('rate_2', 0) - 55
        rec['rate_3'] = rec.get('rate_3', 0) + 56
        out.append(rec)
    return out


